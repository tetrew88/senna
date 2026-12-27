"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLockedError
    target = ExternalHostTarget()
