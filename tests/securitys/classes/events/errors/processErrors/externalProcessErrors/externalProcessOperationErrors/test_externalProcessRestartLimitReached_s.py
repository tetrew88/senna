"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessRestartLimitReached_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessRestartLimitReached
    target = ExternalProcessTarget()
