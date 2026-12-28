"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessNotConform
    target = ExternalProcessTarget()
