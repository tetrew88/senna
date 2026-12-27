"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolSourceNameUpdated
    target = ToolTarget()
