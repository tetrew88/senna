"""extra import"""
from unittest import mock

"""core imports"""
from classes.tools.networkTools.networkTool import NetworkTool

class SimulatedNetwork:
    """
        simulated network: the tests choose the answers of the computers, the real network is never used

            attributes:
                answers: answer of each address, a state ("connected", "timeout"...) or a response time in seconds
                askedAddresses: addresses asked by the monitor
    """

    def __init__(self):
        self.answers = {}
        self.askedAddresses = []

    def install(self, test):
        """
            method used for replace the network during a test
        """
        patcher = mock.patch.object(NetworkTool, "get_host_response", side_effect=self.get_host_response)
        patcher.start()
        test.addCleanup(patcher.stop)

    def get_host_response(self, host: str, port: int, timeout: float = 5.0):
        """
            method used instead of the one of NetworkTool: an unknown address does not answer
        """
        self.askedAddresses.append(host)
        answer = self.answers.get(host, "timeout")

        if isinstance(answer, Exception):
            raise answer

        if isinstance(answer, float):
            return {"state": "connected", "responseTime": answer}

        return {"state": answer, "responseTime": -1.0}
