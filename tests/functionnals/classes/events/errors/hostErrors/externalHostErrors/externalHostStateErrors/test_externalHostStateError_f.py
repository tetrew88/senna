"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostStateError
    target = ExternalHostTarget()
