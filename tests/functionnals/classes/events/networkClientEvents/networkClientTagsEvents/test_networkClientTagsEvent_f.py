"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTagsEvent
    target = NetworkClientTarget()
