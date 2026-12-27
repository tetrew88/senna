"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostNotConform
    target = ExternalHostTarget()
