"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLockedError
    target = ExternalHostTarget()
