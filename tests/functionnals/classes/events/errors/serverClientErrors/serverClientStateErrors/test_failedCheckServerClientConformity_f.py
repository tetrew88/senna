"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedCheckServerClientConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckServerClientConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckServerClientConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckServerClientConformity
    target = ServerClientTarget()
