SRC_DIR=${1:-"./data/processed"}
DATABASE=${2:-neo4j}

NODE_DIR="$SRC_DIR"/nodes
RELS_DIR="$SRC_DIR"/relationships

if [ ! -d "$SRC_DIR" ]; then
    echo "$SRC_DIR does not exist"
fi

TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT

for node_file in "$NODE_DIR"/*.csv; do

    [ -e "$node_file" ] || continue

    if [ -f "$node_file" ]; then

        printf -- '--nodes=%s\n' "$node_file" >> "$TMP_DIR/arg.txt"

    fi
done

for rels_file in "$RELS_DIR"/*.csv; do

    [ -e "$rels_file" ] || continue

    if [ -f "$rels_file" ]; then

        printf -- '--relationships=%s\n' "$rels_file" >> "$TMP_DIR/arg.txt"
    fi
done

neo4j-admin database import full @"$TMP_DIR/arg.txt"