"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCreateExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateExternalProcess
    target = ExternalProcessTarget()
