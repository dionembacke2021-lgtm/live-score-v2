# Plan B sans Internet : transporter une image comme un fichier

Methode 1 (la plus simple, testee) : exporter / importer
    docker save -o live-score.tar live-score:1.0       (sur le poste qui a l'image)
    docker load -i live-score.tar                      (sur le poste qui la recoit, par cle USB)

Methode 2 : registre local (a la place de GHCR)
    docker run -d -p 5000:5000 --name registre registry:2
    docker tag live-score:1.0 localhost:5000/live-score:1.0
    docker push localhost:5000/live-score:1.0
Hors-ligne, l'image registry:2 se precharge avec docker save / docker load.
