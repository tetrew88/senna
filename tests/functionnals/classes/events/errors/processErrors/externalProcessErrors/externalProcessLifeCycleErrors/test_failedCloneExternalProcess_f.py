"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCloneExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneExternalProcess
    target = ExternalProcessTarget()
