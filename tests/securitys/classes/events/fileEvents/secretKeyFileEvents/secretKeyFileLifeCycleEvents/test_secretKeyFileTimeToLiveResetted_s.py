"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTimeToLiveResetted
    target = SecretKeyFileTarget()
