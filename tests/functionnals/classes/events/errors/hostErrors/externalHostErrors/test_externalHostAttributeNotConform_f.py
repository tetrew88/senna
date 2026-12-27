"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostAttributeNotConform
    target = ExternalHostTarget()
