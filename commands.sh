
start-proxy (){
	cd $PROJECT_PATH
	cd proxy
	
	./start "@$"

    cd $PROJECT_PATH
}

start (){
	if [ -z "$1" ]; then
		echo " * No server name provided"
		return 1
	fi
	SERVER_NAME=$1
	shift
	echo " * Starting server: $SERVER_NAME"
	
	cd $PROJECT_PATH
	
	./servers/$SERVER_NAME/start "@$"

    cd $PROJECT_PATH
}


process-secrets (){
    python $PROJECT_PATH/utils/secrets.py "$@"
}


attach (){
    tmux attach -t minecraft
}

list (){
    tmux list-windows -t minecraft
}








