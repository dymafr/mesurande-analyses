-- On garde tous les clients (LEFT JOIN), puis ceux qui n'ont rien trouvé en face (IS NULL).
SELECT clients.client_id
FROM clients
LEFT JOIN commandes ON commandes.client_id = clients.client_id
WHERE commandes.commande_id IS NULL;
