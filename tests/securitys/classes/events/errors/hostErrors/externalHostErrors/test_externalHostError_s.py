"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostError
    target = ExternalHostTarget()
