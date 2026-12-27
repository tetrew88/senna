"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostNotConform
    target = ExternalHostTarget()
