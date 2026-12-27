"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientTagsUpdated
    target = NetworkClientTarget()
