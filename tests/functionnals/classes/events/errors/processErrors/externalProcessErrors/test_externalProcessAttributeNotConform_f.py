"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessAttributeNotConform
    target = ExternalProcessTarget()
