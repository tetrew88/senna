"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostLifeCycleError
    target = SennaHostTarget()
