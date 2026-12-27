"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientTagsEvents.networkClientTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientTagsUpdated
    target = NetworkClientTarget()
