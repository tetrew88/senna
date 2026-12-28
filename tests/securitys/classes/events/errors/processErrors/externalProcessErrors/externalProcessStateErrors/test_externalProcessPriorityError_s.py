"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessPriorityError
    target = ExternalProcessTarget()
