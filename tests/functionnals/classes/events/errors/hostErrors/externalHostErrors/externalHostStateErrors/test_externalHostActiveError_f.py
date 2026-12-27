"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostActiveError
    target = ExternalHostTarget()
