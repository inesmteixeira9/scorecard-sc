from dev.batch_test import batch_predict
import logging
import argparse

scorecard_tools_logger = logging.getLogger('scorecard_tools')

def str2bool(v):
    return v.lower() in ("yes", "true", "t", "1")

if __name__ == '__main__':
    try:
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        parser = argparse.ArgumentParser("Testing Get Predict")
        parser.add_argument('--verbose', type=str2bool, required=False)
        args = parser.parse_args()

        # Control other logs visibility
        if args.verbose:
            # Show logs at DEBUG level
            scorecard_tools_logger.setLevel(logging.DEBUG)
            
        else:
            # Silence get_predict logs by raising level to WARNING+
            scorecard_tools_logger.setLevel(logging.WARNING)
        
        event = {
            'queryStringParameters': {
                'model_name': 'sc',
                'start_date': '20251030',#'20251001',
                'end_date': '20251031'
            },
            'body': {}
        }
        context = None
        
        response = batch_predict.run_model(event, context)
        
        # pprint.pprint(json.loads(response['body']))
        scorecard_tools_logger.info(f" headers: {response['headers']}")
        scorecard_tools_logger.info(f" statusCode: {response['statusCode']}")

    except Exception as e:
        scorecard_tools_logger.error(e)
        raise e