-- Le regroupement se fait sur le client, pas sur son type.
SELECT clients.client_id, clients.type, SUM(commandes.montant) AS total
FROM clients
JOIN commandes ON commandes.client_id = clients.client_id
GROUP BY clients.client_id, clients.type;
