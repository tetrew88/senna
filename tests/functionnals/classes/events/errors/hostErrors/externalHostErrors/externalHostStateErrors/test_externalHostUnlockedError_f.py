"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostUnlockedError
    target = ExternalHostTarget()
