this_folder="$(realpath $(dirname $0))"
echo " * Starting from folder: $this_folder"
cd $this_folder

varfile="./vars.sh"

export DNS_SUBDOMAIN="minecraft"
python ../../utils/update-dns.py -v || echo " * Failed to update DNS"

if [[ -f "$varfile" ]]; then
    source "$varfile"
else
    echo "Var file not found: $varfile"
    exit 1
fi

echo " * Sourced var file: $varfile"

echo " * Starting: $SERVER_NAME"
python ../../utils/secrets.py $SECRETS_NEEDED


tmux has-session -t $TMUX_SESSION || tmux new -A -d -s $TMUX_SESSION -n $TMUX_NAME

tmux new-window -d -S -t $TMUX_SESSION -n $TMUX_NAME

if $(tmux has-session -t $TMUX_SESSION:$TMUX_NAME) ; then
    echo " * Starting: $SERVER_FILE"
    tmux has-session -t $TMUX_SESSION:$TMUX_NAME.1 || tmux split-window -t $TMUX_SESSION:$TMUX_NAME -h
    tmux send-keys -t $TMUX_SESSION:$TMUX_NAME.0 "java -Xms$MIN_MEM -Xmx$MAX_MEM -jar $SERVER_FILE" Enter
else
    echo " * Server already started"
fi
