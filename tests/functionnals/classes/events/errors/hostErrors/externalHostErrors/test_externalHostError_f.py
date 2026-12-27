"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostError
    target = ExternalHostTarget()
