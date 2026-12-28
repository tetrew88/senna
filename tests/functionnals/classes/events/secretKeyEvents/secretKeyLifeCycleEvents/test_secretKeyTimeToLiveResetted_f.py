"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTimeToLiveResetted
    target = SecretKeyTarget()
