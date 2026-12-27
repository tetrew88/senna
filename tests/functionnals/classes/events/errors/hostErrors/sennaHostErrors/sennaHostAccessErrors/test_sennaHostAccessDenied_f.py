"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostAccessDenied
    target = SennaHostTarget()
