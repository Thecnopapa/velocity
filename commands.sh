
start-proxy (){
	cd $PROJECT_PATH || return 1
	cd proxy || return 1
	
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
	
	cd $PROJECT_PATH || return 1
	cd servers || return 1
	cd $1 || return 1
	
	./start "@$"
}


process-secrets (){
    python $PROJECT_PATH/utils/secrets.py "$@"
}










