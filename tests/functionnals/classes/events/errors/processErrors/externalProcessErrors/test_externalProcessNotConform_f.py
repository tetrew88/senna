"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessNotConform
    target = ExternalProcessTarget()
