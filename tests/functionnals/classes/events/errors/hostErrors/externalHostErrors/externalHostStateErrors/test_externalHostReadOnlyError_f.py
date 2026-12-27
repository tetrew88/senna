"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostReadOnlyError
    target = ExternalHostTarget()
