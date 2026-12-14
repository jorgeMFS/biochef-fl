# Distributed Flower run

This Flower App uses one SuperLink as the coordinator and one SuperNode per TRE.
The client node configuration assigns the local region and the local workbook path;
the workbook is not included in the Flower App Bundle.

## Prepare the app

Install Flower 1.45.0 and the app dependencies on the machine that submits runs,
the SuperLink host, and all SuperNode hosts. For isolated TRE environments, stage
the dependencies through the approved offline process before starting the runtime.

Build and inspect the app bundle:

```sh
flwr build --app ./flowerapp
```

## Start the federation

Start the SuperLink on the coordinator machine with a TLS certificate issued by
the TRE's trusted CA. Bind it to the coordinator's private interface:

```sh
flower-superlink \
  --host <coordinator-private-ip> \
  --port 8000 \
  --ssl-ca-certfile /path/to/tre-ca.crt \
  --ssl-certfile /path/to/superlink.crt \
  --ssl-keyfile /path/to/superlink.key \
  --disable-runtime-dependency-installation
```

`tre-ca.crt` is the public CA certificate used by SuperNodes and the submitting
Flower CLI to verify the SuperLink. `superlink.crt` identifies the SuperLink;
`superlink.key` is its matching private key and must stay on the coordinator.
For a laptop-only prototype, Flower's
[TLS guide](https://flower.ai/docs/framework/how-to-enable-tls-connections.html)
describes generating test certificates for `localhost`/`127.0.0.1`. Do not use
those prototype certificates for TRE deployment; use certificates trusted by
the TRE environment.

On each TRE, start one SuperNode and point it at the SuperLink. Use the CA
certificate to verify the SuperLink certificate and set that TRE's local region
and workbook path:

```sh
flower-supernode \
  --superlink <coordinator-private-ip>:8000 \
  --root-certificates /path/to/tre-ca.crt \
  --node-config 'region="Portugal" data-path="/local/path/c19_data_for_FL.xlsx"'
```

Use `region="Macau"` and `region="Guangdong"` on the other two nodes. SuperNodes
initiate the connection to the SuperLink; each node's Runtime API stays on its
local host.

## Laptop deployment test

For a laptop-only test of the deployment setup, run the SuperLink and three
SuperNodes as separate processes, using `--insecure` only on the trusted laptop.
Use an absolute workbook path so every SuperNode can find it:

```sh
flower-superlink --insecure --host 127.0.0.1 --port 8000
flower-supernode --insecure --superlink 127.0.0.1:8000 --host 127.0.0.1 --port 9094 --node-config 'region="Portugal" data-path="/absolute/path/to/c19_data_for_FL.xlsx"'
flower-supernode --insecure --superlink 127.0.0.1:8000 --host 127.0.0.1 --port 9095 --node-config 'region="Macau" data-path="/absolute/path/to/c19_data_for_FL.xlsx"'
flower-supernode --insecure --superlink 127.0.0.1:8000 --host 127.0.0.1 --port 9096 --node-config 'region="Guangdong" data-path="/absolute/path/to/c19_data_for_FL.xlsx"'
```

Run each command in its own terminal. Add this profile to the Flower
configuration file shown by `flwr config list` (normally `~/.flwr/config.toml`),
not to this app's `pyproject.toml`:

```toml
[superlink.laptop]
address = "127.0.0.1:8000"
insecure = true
```

Submit to that profile with `flwr run ./flowerapp laptop --stream`. The built-in
`local` profile may use Flower's managed simulation runtime instead; it does not
use the SuperNodes started above. Never use `--insecure` for TRE deployment.

## Submit a run

On the machine submitting the run, add a named connection to its Flower
configuration file (`flwr config list` shows the file location):

```toml
[superlink.tre]
address = "<coordinator-private-ip>:8000"
root-certificates = "/path/to/tre-ca.crt"
```

Then submit the app:

```sh
flwr run ./flowerapp tre --stream
```

Set `output-dir` in `pyproject.toml` to an absolute writable path on the
coordinator before building or submitting the app.

The app defaults to 200 rounds, learning rate `0.003`, seed `1`, persistent
client optimizers, and the train-only scaler. Override these through Flower's
`--run-config` option as needed. Run output is written on the SuperLink host
under `<output-dir>/run_<run-id>`.
