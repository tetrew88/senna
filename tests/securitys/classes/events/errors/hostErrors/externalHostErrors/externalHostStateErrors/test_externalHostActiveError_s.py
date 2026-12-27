"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostActiveError
    target = ExternalHostTarget()
