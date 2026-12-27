"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLifeCycleError
    target = SennaHostTarget()
