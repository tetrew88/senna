"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedUpdateExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcess
    target = ExternalProcessTarget()
