"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostStateError
    target = ExternalHostTarget()
