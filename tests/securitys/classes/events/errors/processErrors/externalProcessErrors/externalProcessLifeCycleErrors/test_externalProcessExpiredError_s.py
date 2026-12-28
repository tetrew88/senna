"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.externalProcessExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessExpiredError
    target = ExternalProcessTarget()
