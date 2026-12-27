"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientLifeCycleError
    target = ServerClientTarget()
