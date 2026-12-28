"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTimeToLiveResetted
    target = SecretKeyFileTarget()
