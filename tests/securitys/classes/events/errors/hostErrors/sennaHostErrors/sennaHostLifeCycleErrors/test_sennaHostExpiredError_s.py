"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostExpiredError
    target = SennaHostTarget()
