"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageLifeCycleError
    target = MessageTarget()
