"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostAttributeNotConform
    target = ExternalHostTarget()
