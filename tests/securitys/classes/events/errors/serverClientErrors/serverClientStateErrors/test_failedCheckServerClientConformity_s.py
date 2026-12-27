"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedCheckServerClientConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckServerClientConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckServerClientConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckServerClientConformity
    target = ServerClientTarget()
