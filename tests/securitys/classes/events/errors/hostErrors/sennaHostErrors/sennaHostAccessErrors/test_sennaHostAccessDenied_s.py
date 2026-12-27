"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostAccessDenied
    target = SennaHostTarget()
