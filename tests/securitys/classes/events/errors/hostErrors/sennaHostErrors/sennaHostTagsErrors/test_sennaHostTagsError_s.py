"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.sennaHostTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTagsError
    target = SennaHostTarget()
