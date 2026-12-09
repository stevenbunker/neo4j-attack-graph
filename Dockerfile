ARG NEO4J_VERSION=2026.10-trixie

FROM neo4j:${NEO4J_VERSION} AS builder
COPY ./data/processed /import/
COPY ./scripts/import_data.sh /opt/graph-import/import_data.sh
RUN chown neo4j /opt/graph-import/import_data.sh
USER neo4j
RUN chmod +x /opt/graph-import/import_data.sh
RUN /opt/graph-import/import_data.sh /import

# # Stage 2: runtime image with the pre-built store
# FROM neo4j:${NEO4J_VERSION}
# COPY --from=builder --chown=neo4j:neo4j /data /data
# EXPOSE 7474
# EXPOSE 7687