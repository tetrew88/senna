"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.networkServerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerExpiredError
    target = NetworkServerTarget()
