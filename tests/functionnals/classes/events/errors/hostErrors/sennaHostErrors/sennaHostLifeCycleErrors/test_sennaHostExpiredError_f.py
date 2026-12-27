"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostExpiredError
    target = SennaHostTarget()
