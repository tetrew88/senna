"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.sennaHostMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostMetadataError
    target = SennaHostTarget()
