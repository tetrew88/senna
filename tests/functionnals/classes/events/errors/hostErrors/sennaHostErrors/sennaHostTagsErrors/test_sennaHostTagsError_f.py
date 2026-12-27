"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.sennaHostTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTagsError
    target = SennaHostTarget()
