"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessAttributeNotConform
    target = ExternalProcessTarget()
