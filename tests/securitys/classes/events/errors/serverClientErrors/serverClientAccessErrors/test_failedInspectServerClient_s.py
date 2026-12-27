"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.failedInspectServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectServerClient
    target = ServerClientTarget()
