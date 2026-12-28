"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedRefreshExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshExternalProcess
    target = ExternalProcessTarget()
