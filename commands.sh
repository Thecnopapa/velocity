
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
	
	./servers/$SERVER_NAME/start.sh "@$"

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


create-server (){
	cd $PROJECT_PATH
	if [[ -z "$1" ]]; then
		echo " * No server name provided"
	else
		mkdir servers || echo "servers dir already exists"
        cd servers
		if [[ -d $1 ]]; then
			echo " * Server already exists: $1"
		else

			mkdir $1
			cd $1
			template_folder="$PROJECT_PATH/template"
			cp "$template_folder/vars.sh" .
			cp "$template_folder/replacements.txt" .
			ln -sf "$template_folder/start.sh" .
			chmod +x ./start.sh
			echo " * New server ready: $1"
		fi
	fi

}


modpack (){
	if [[ -f ./vars.sh ]]; then
		source ./vars.sh
		python $PROJECT_PATH/utils/install-modpack.py "$@"
	else
		echo " * Vars file not found"
	fi
}




