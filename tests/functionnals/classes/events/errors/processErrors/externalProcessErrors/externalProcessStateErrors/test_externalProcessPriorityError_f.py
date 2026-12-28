"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.externalProcessPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessPriorityError
    target = ExternalProcessTarget()
