set -e
export PATH=$PATH WP_CLI_ALLOW_ROOT=1
cp -r wpA wpB
for x in A B; do cd wp$x; unzip -q ../sq.zip -d wp-content/plugins; cp wp-content/plugins/sqlite-database-integration/db.copy wp-content/db.php; sed -i "s#{SQLITE_IMPLEMENTATION_FOLDER_PATH}#$PWD/wp-content/plugins/sqlite-database-integration#; s#{SQLITE_PLUGIN}#sqlite-database-integration/load.php#" wp-content/db.php
cp wp-config-sample.php wp-config.php; port=$([ $x = A ] && echo 8101 || echo 8102)
php ../wp.phar --allow-root core install --url=http://127.0.0.1:$port --title="Harrow & Finch Interiors" --admin_user=admin --admin_password=x9test --admin_email=a@example.com --skip-email
php ../wp.phar --allow-root rewrite structure '/%postname%/' ; cd ..; done
cd wpB; unzip -q ../el.zip -d wp-content/plugins; unzip -q ../he.zip -d wp-content/themes; php ../wp.phar --allow-root theme activate hello-elementor; php ../wp.phar --allow-root plugin activate elementor; php ../wp.phar --allow-root plugin list; cd ..
