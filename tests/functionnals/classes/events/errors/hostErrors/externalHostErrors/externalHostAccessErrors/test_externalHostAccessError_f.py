"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.externalHostAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostAccessError
    target = ExternalHostTarget()
