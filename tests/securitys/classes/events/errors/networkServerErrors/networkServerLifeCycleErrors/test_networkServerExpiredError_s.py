"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerExpiredError
    target = NetworkServerTarget()
