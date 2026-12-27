"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostAccessError
    target = ExternalHostTarget()
