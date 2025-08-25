from fastapi import FastAPI
from supportbot.webhook import routes
from asgi_monitor.integrations.fastapi import setup_metrics, MetricsConfig
from supportbot.webhook.config.models.main import WebhookConfig
from supportbot.common.config.models.paths import Paths
from supportbot.common.config.parser.paths import common_get_paths


def create_app(config: WebhookConfig) -> FastAPI:
    app = FastAPI()
    app.include_router(routes.setup())
    # middlewares.setup(app, config)
    # setup_metrics(
    #     app,
    #     MetricsConfig(
    #         # TODO: what is include_metrics_endpoint, include_trace_exemplar
    #         app_name=config.app.name,
    #         include_metrics_endpoint=True,
    #         include_trace_exemplar=True,
    #     )
    # )

    return app


def get_paths() -> Paths:
    return common_get_paths("WEBHOOK_PATH")