# Assignment
You can set the initial configuration of the machine via tkintor GUI and start.
The machine will start tightening the bolt instances from the bolts list in `botls_sample.py`. Currently there are only 3 samples set.
By setting different configurations variables the machine may end up in the error state.

# Docker / docker-compose
In order to use docker, please run the following commands:

```
docker build -t smart-tensioner -f docker/dockerfile .
docker-compose -f docker/docker-compose.yml up  
``` 
If you are using windows, in order to use the GUI, you need to have **Xming** installed.

