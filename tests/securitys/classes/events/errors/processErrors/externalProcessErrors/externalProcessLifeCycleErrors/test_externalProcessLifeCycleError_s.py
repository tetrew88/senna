"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessLifeCycleError
    target = ExternalProcessTarget()
