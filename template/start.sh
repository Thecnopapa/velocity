this_folder="$(realpath $(dirname $0))"
echo " * Starting from folder: $this_folder"

varfile="$this_folder/vars.sh"

if [[ -f "$varfile" ]]; then
    source "$varfile"
else
    echo "Var file not found: $varfile"
    exit 1
fi

echo " * Sourced var file: $varfile"

echo " * Starting: $SERVER_NAME"
cd $PROJECT_PATH/$SERVER_PATH
python $PROJECT_PATH/utils/secrets.py $TMUX_NAME

tmux new -A -d -s $TMUX_SESSION -n $TMUX_NAME

if [ -z $(list | grep $TMUX_NAME) ]; then
    echo " * Starting: $SERVER_FILE"
    tmux split-window -t $TMUX_SESSION:$TMUX_NAME -h
    tmux send-keys -t $TMUX_SESSION:$TMUX_NAME.0 'java -jar $SERVER_FILE' Enter

else
    echo " * Server already started"
fi

tmux attach $TMUX_SESSION:$TMUX_NAME.1