"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostReadOnlyError
    target = ExternalHostTarget()
