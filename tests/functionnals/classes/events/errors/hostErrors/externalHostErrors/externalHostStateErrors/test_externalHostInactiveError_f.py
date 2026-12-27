"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostInactiveError
    target = ExternalHostTarget()
